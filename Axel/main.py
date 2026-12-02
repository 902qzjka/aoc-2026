import sys
import importlib
import argparse
import days

DEFAULTDAY = "day1"

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument('day',nargs='?',default=DEFAULTDAY)
    parser.add_argument('-t',nargs='?',const='test',default='')

    args = parser.parse_args()

    print(f"{args.day}:")

    my_module = importlib.import_module(f"days.{args.day}")
    my_module.main(f"inputfiles/{args.day+args.t}")


if __name__ == "__main__":
    main()