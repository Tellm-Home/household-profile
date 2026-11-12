import Foundation
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers
// usage: swift generator/tools/crop_sheet.swift <sheet.png> <outdir>  < lines "file<TAB>x<TAB>y<TAB>w<TAB>h" (pixels)
// Crops each window from the sheet, trims it to its visible pixels (+2px), keeps true alpha.
let a = CommandLine.arguments
let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: a[1]) as CFURL, nil)!
let img = CGImageSourceCreateImageAtIndex(src, 0, nil)!
let W = img.width, H = img.height
var px = [UInt8](repeating: 0, count: W*H*4)
let ctx = CGContext(data: &px, width: W, height: H, bitsPerComponent: 8, bytesPerRow: W*4, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.draw(img, in: CGRect(x: 0, y: 0, width: W, height: H))
let corners = [(0,0),(W-1,0),(0,H-1),(W-1,H-1)].map { Int(px[($0.1*W+$0.0)*4+3]) }
print("sheet corner alpha", corners)
let full = ctx.makeImage()!
while let line = readLine() {
  let f = line.split(separator: "\t").map(String.init); if f.count < 5 { continue }
  var x0 = max(0, Int(Double(f[1])!.rounded(.down))), y0 = max(0, Int(Double(f[2])!.rounded(.down)))
  var x1 = min(W-1, Int((Double(f[1])! + Double(f[3])!).rounded(.up))), y1 = min(H-1, Int((Double(f[2])! + Double(f[4])!).rounded(.up)))
  var bx0 = x1, by0 = y1, bx1 = x0, by1 = y0, edge = 0
  for y in y0...y1 { for x in x0...x1 where px[(y*W+x)*4+3] > 8 {
    bx0 = min(bx0, x); bx1 = max(bx1, x); by0 = min(by0, y); by1 = max(by1, y)
    if x == x0 || x == x1 || y == y0 || y == y1 { edge += 1 } } }
  x0 = max(x0, bx0-2); y0 = max(y0, by0-2); x1 = min(x1, bx1+2); y1 = min(y1, by1+2)
  let c = full.cropping(to: CGRect(x: x0, y: y0, width: x1-x0+1, height: y1-y0+1))!
  let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: a[2] + "/" + f[0] + ".png") as CFURL, UTType.png.identifier as CFString, 1, nil)!
  CGImageDestinationAddImage(dst, c, nil); CGImageDestinationFinalize(dst)
  print(f[0], c.width, c.height, "edge-pixels:", edge)
}
