import sys

def main():
    lines = [line.split() for line in sys.stdin.read().splitlines() if line.strip()]

    pegs = []
    for parts in lines[:3]:
        n = int(parts[0])
        pegs.append([int(x) for x in parts[1:1 + n]])   

    print(pegs)



    





if __name__ == "__main__":
    main()