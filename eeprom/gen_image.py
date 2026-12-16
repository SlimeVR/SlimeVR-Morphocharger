# generates a binary file with the eeprom settings for the charger

import argparse
import random
import time

from eeprom_image import build_image


def timestamp_to_32bit_hash() -> str:
  rng = random.Random(time.time_ns())
  return f"{rng.getrandbits(32):08X}"

def main():
  parser = argparse.ArgumentParser(
      description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
  )
  parser.add_argument(
      "--serial",
      help="USB serial number string (defaults to a 32-bit hash when omitted)",
  )
  parser.add_argument("--output", required=True, help="path to the output bin")
  args = parser.parse_args()

  try:
    if not args.serial:
      args.serial = timestamp_to_32bit_hash()

    image = build_image(args.serial)
    with open(args.output, "wb") as f:
      f.write(image)
    print(f"Generated bin with serial: {args.serial}")
  except ValueError as e:
    print(e)
    return


if __name__ == "__main__":
  main()
