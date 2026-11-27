import sys

def traffic_fine(violation):
    if violation == "No Helmet":
        fine = 500
    elif violation == "Signal Jumping":
        fine = 1000
    elif violation == "Over Speeding":
        fine = 2000
    else:
        fine = 0

    return fine

if __name__ == "__main__":
    vehicle = sys.argv[1]
    violation = sys.argv[2]

    fine = traffic_fine(violation)

    print("Vehicle Number:", vehicle)
    print("Violation:", violation)
    print("Total Fine:", fine)