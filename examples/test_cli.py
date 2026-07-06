import argparse
import sys
from audio_drc.pipeline import AudioPipeline

parser = argparse.ArgumentParser(
    description="Intelligent Dynamic Range Compressor and Analysis Tool",
    formatter_class=argparse.ArgumentDefaultsHelpFormatter
)

parser.add_argument("-i", "--input", required=True, 
                    help="Path to the input video/audio file")

parser.add_argument("-o", "--output",
                    help="Path to the output file")

parser.add_argument("--analyze-only", action="store_true", 
                    help="Only perform analysis and print the suggested FFmpeg command without generating an output file")

parser.add_argument("-w", "--window", type=float, default=0.25, 
                    help="Size of the RMS analysis window in seconds")

args = parser.parse_args()
if not args.analyze_only and args.output is None:
    parser.error("-o/--output is required unless --analyze-only is specified")

try:
    print(f"Starting analysis on: {args.input}")
    print(f"RMS window configured to: {args.window}s")
    
    pipeline = AudioPipeline()
    
    result = pipeline.run(
        input_file=args.input,
        output_file="/path/to/output.ext" if (args.analyze_only and args.output is None) else args.output,
        execute=not args.analyze_only,
        rms_window=args.window
    )
    
    print("\n--- RESULTS OF THE ANALYSIS ---")
    print(f"Original LRA (LUFS): {result.loudness.input_lra}")
    print(f"Compressor Threshold: {result.compressor.threshold}")
    
    print("\n--- SUGGESTED FFMPEG COMMAND ---")
    print(" ".join(result.command))
    
    if args.analyze_only:
        print("\n(Analysis mode completed. No output file was generated.)")
    else:
        print("\nProcessing completed successfully!")
        
except Exception as e:
    print(f"\n[ERROR] The execution failed: {str(e)}", file=sys.stderr)
    sys.exit(1)
