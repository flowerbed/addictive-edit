import AVFoundation
import Vision
import CoreImage
import Foundation
let a=CommandLine.arguments
let asset=AVURLAsset(url:URL(fileURLWithPath:a[1]))
let out=a[2]; let t0=Double(a[3])!, dur=Double(a[4])!
let track=asset.tracks(withMediaType:.video)[0]
let r=try! AVAssetReader(asset:asset)
r.timeRange=CMTimeRange(start:CMTime(seconds:t0,preferredTimescale:600),duration:CMTime(seconds:dur,preferredTimescale:600))
let o=AVAssetReaderTrackOutput(track:track,outputSettings:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA])
r.add(o); r.startReading()
let req=VNGeneratePersonSegmentationRequest(); req.qualityLevel = .accurate; req.outputPixelFormat=kCVPixelFormatType_OneComponent8
let ctx=CIContext(); let seq=VNSequenceRequestHandler(); var n=0
while let s=o.copyNextSampleBuffer(), let pb=CMSampleBufferGetImageBuffer(s) { autoreleasepool{
  try! seq.perform([req],on:pb)
  let m=CIImage(cvPixelBuffer:req.results![0].pixelBuffer)
  let w=CGFloat(CVPixelBufferGetWidth(pb)),h=CGFloat(CVPixelBufferGetHeight(pb))
  let sc=m.transformed(by:CGAffineTransform(scaleX:w/m.extent.width,y:h/m.extent.height))
  try! ctx.writePNGRepresentation(of:sc,to:URL(fileURLWithPath:String(format:"%@/m%05d.png",out,n)),format:.L8,colorSpace:CGColorSpaceCreateDeviceGray())
  n+=1 } }
print("frames",n)
