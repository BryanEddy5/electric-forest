import AppKit
import CoreGraphics
import ApplicationServices
// phone check | win | tap X Y | swipe X1 Y1 X2 Y2 | scroll DY | type TEXT | key CODE [cmd]   (fractions 0..1 of the iPhone Mirroring window)
// Refuses to act while a person used the keyboard or mouse in the last 4 s, or if iPhone Mirroring is not in front.
let B = "com.apple.ScreenContinuity"
let a = CommandLine.arguments, cmd = a.count > 1 ? a[1] : "check"
func idle() -> Double { [CGEventType.keyDown, .leftMouseDown, .mouseMoved, .scrollWheel].map { CGEventSource.secondsSinceLastEventType(.hidSystemState, eventType: $0) }.min()! }
func isFront() -> Bool { NSWorkspace.shared.frontmostApplication?.bundleIdentifier == B }
if cmd == "check" {
    print("accessibility", AXIsProcessTrusted(), "screen", CGPreflightScreenCaptureAccess(), "post", CGPreflightPostEventAccess(), "idle", idle(), "front", NSWorkspace.shared.frontmostApplication?.localizedName ?? "?"); exit(0)
}
let list = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]]
var win: (id: Int, r: CGRect)?
for w in list where (w[kCGWindowOwnerName as String] as? String) == "iPhone Mirroring" && (w[kCGWindowLayer as String] as? Int) == 0 {
    let b = CGRect(dictionaryRepresentation: w[kCGWindowBounds as String] as! CFDictionary)!
    if b.height > 400 { win = (w[kCGWindowNumber as String] as! Int, b); break }
}
guard let w = win else { print("no iPhone Mirroring window"); exit(1) }
if cmd == "win" { print(w.id, Int(w.r.minX), Int(w.r.minY), Int(w.r.width), Int(w.r.height), "front", isFront(), "idle", idle()); exit(0) }
func need() { if !isFront() { print("STOP: iPhone Mirroring is not in front"); exit(3) } }
func front() {
    let mine = (try? String(contentsOfFile: "last", encoding: .utf8)).flatMap(Double.init).map { Date().timeIntervalSince1970 - $0 } ?? 1e9
    if idle() < 4 && idle() < mine - 0.4 { print("STOP: someone is using this Mac"); exit(2) }
    if !isFront() { NSRunningApplication.runningApplications(withBundleIdentifier: B).first?.activate(options: []); RunLoop.main.run(until: Date(timeIntervalSinceNow: 0.9)) }
    need()
}
func pt(_ i: Int) -> CGPoint { CGPoint(x: w.r.minX + CGFloat(Double(a[i])!) * w.r.width, y: w.r.minY + CGFloat(Double(a[i + 1])!) * w.r.height) }
func mouse(_ t: CGEventType, _ p: CGPoint) { CGEvent(mouseEventSource: nil, mouseType: t, mouseCursorPosition: p, mouseButton: .left)!.post(tap: .cghidEventTap) }
switch cmd {
case "tap": front(); let p = pt(2); mouse(.mouseMoved, p); usleep(150_000); need(); mouse(.leftMouseDown, p); usleep(90_000); mouse(.leftMouseUp, p)
case "swipe": front(); let p = pt(2), q = pt(4); mouse(.mouseMoved, p); usleep(150_000); need(); mouse(.leftMouseDown, p)
    for i in 1...20 { let f = CGFloat(i) / 20; mouse(.leftMouseDragged, CGPoint(x: p.x + (q.x - p.x) * f, y: p.y + (q.y - p.y) * f)); usleep(16_000) }
    mouse(.leftMouseUp, q)
case "scroll": front(); let p = CGPoint(x: w.r.midX, y: w.r.midY); mouse(.mouseMoved, p); usleep(150_000)
    for _ in 1...15 { need(); CGEvent(scrollWheelEvent2Source: nil, units: .pixel, wheelCount: 1, wheel1: Int32(a[2])! / 15, wheel2: 0, wheel3: 0)!.post(tap: .cghidEventTap); usleep(16_000) }
case "type": front(); for c in a[2].utf16 { var u = c; for down in [true, false] { need(); let e = CGEvent(keyboardEventSource: nil, virtualKey: 0, keyDown: down)!; e.keyboardSetUnicodeString(stringLength: 1, unicodeString: &u); e.post(tap: .cghidEventTap); usleep(40_000) } }
case "key": front(); for down in [true, false] { need(); let e = CGEvent(keyboardEventSource: nil, virtualKey: CGKeyCode(Int(a[2])!), keyDown: down)!; if a.count > 3 && a[3] == "cmd" { e.flags = .maskCommand }; e.post(tap: .cghidEventTap); usleep(60_000) }
default: print("unknown"); exit(1)
}
if !["win", "check"].contains(cmd) { usleep(50_000); try? String(Date().timeIntervalSince1970).write(toFile: "last", atomically: true, encoding: .utf8) }
