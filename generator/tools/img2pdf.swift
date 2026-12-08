import Foundation; import CoreGraphics
// usage: [PDF_TITLE=...] img2pdf out.pdf pageWidthPx page1.jpg page2.jpg ... (one 2x image per PDF page)
// Phone-sized pages: a single very tall page looked blurry when opened on an iPhone.
let a = CommandLine.arguments; let k: CGFloat = 0.75
let width = CGFloat(Double(a[2])!) * k
var first = CGRect(x: 0, y: 0, width: width, height: width)
let ctx = CGContext(URL(fileURLWithPath: a[1]) as CFURL, mediaBox: &first, [kCGPDFContextTitle as String: ProcessInfo.processInfo.environment["PDF_TITLE"] ?? "Household profile", kCGPDFContextCreator as String: "M"] as CFDictionary)!
for p in a[3...] {
  let img = CGImage(jpegDataProviderSource: CGDataProvider(url: URL(fileURLWithPath: p) as CFURL)!, decode: nil, shouldInterpolate: true, intent: .defaultIntent)!
  var box = CGRect(x: 0, y: 0, width: width, height: (CGFloat(img.height) / CGFloat(img.width) * width).rounded())
  let info = [kCGPDFContextMediaBox as String: Data(bytes: &box, count: MemoryLayout<CGRect>.size)] as CFDictionary
  ctx.beginPDFPage(info)
  ctx.draw(img, in: box)
  ctx.endPDFPage()
}
ctx.closePDF()
