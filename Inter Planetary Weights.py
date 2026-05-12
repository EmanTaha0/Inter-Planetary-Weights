import pickle

def loadHistoryEMT(sFilenameEMT):
    try:
        with open(sFilenameEMT, "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return {}

def saveHistoryEMT(sFilenameEMT, dictDataEMT):
    with open(sFilenameEMT, "wb") as file:
        pickle.dump(dictDataEMT, file)

def displayHistoryEMT(dictHistoryEMT):
    for sPersonNameEMT, dictWeightsEMT in dictHistoryEMT.items():
        print(f"\n{sPersonNameEMT}, here are your weights in the solar system:")
        for sPlanetEMT, fWeightEMT in dictWeightsEMT.items():
            print(f"{sPlanetEMT:10s} {fWeightEMT:10.2f}")

def calculateWeightsEMT(fEarthWeightEMT, dictGravityEMT):
    return {sPlanetEMT: fEarthWeightEMT * fGravityEMT
            for sPlanetEMT, fGravityEMT in dictGravityEMT.items()}

def main():
    sFilenameEMT = "etPlanetaryWeights.db"
    dictPlanetHistoryEMT = loadHistoryEMT(sFilenameEMT)

    dictGravityEMT = {
        "Mercury": 0.38, "Venus": 0.91, "Moon": 0.165, "Mars": 0.38,
        "Jupiter": 2.34, "Saturn": 0.93, "Uranus": 0.92,
        "Neptune": 1.12, "Pluto": 0.066
    }

    while True:

        # History
        sSeeHistoryEMT = input("Would you like to see history? (Y/N): ").strip()
        if sSeeHistoryEMT.lower() == "y":
            displayHistoryEMT(dictPlanetHistoryEMT)

        # ask for name
        sNameEMT = input("\nEnter your name (Enter to quit): ").strip()
        if sNameEMT == "":
            break

        # Check duplicate name
        if sNameEMT.lower() in (s.lower() for s in dictPlanetHistoryEMT):
            print("Name already exists. Please enter a unique name.")
            continue

        # Get Earth weight
        while True:
            try:
                fEarthWeightEMT = float(input("Enter your weight on Earth: "))
                break
            except ValueError:
                print("Invalid input. Enter a numeric value.")

        # Calculate weights
        dictPersonWeightsEMT = calculateWeightsEMT(fEarthWeightEMT, dictGravityEMT)

        print(f"\n{sNameEMT}'s Solar System Weights:")
        for sPlanetEMT, fWeightEMT in dictPersonWeightsEMT.items():
            print(f"Weight on {sPlanetEMT:<10}: {fWeightEMT:10.2f}")

        # Save to history
        dictPlanetHistoryEMT[sNameEMT] = dictPersonWeightsEMT
        saveHistoryEMT(sFilenameEMT, dictPlanetHistoryEMT)

        print("Data saved successfully.")

main()
