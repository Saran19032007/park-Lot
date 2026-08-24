#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAX_SLOTS 20
#define REG_NO_LEN 20

typedef struct {
    int slotNumber;
    char regNumber[REG_NO_LEN];
    int occupied;
    time_t arrivalTime;
} ParkingSlot;

ParkingSlot parkingLot[MAX_SLOTS];

void initializeSlots() {
    for (int i = 0; i < MAX_SLOTS; i++) {
        parkingLot[i].slotNumber = i + 1;
        parkingLot[i].occupied = 0;
        parkingLot[i].arrivalTime = 0;
        strcpy(parkingLot[i].regNumber, "");
    }
}

void parkVehicle() {
    char regNum[REG_NO_LEN];
    printf("Enter vehicle registration number: ");
    scanf("%s", regNum);

    for (int i = 0; i < MAX_SLOTS; i++) {
        if (!parkingLot[i].occupied) {
            parkingLot[i].occupied = 1;
            strcpy(parkingLot[i].regNumber, regNum);
            parkingLot[i].arrivalTime = time(NULL);
            printf("Vehicle parked at slot %d.\n", parkingLot[i].slotNumber);
            return;
        }
    }
    printf("Parking lot is full!\n");
}

void removeVehicle() {
    int slot;
    printf("Enter slot number to free: ");
    scanf("%d", &slot);

    if (slot < 1 || slot > MAX_SLOTS) {
        printf("Invalid slot number.\n");
        return;
    }

    if (parkingLot[slot - 1].occupied) {
        time_t exitTime = time(NULL);
        double duration = difftime(exitTime, parkingLot[slot - 1].arrivalTime);

        printf("Vehicle with registration number %s removed from slot %d.\n",
               parkingLot[slot - 1].regNumber, slot);

        int hours = (int)(duration / 3600);
        int minutes = (int)((duration - hours * 3600) / 60);
        int seconds = (int)(duration - hours * 3600 - minutes * 60);

        printf("Parked duration: %02d:%02d:%02d (hh:mm:ss)\n", hours, minutes, seconds);

        parkingLot[slot - 1].occupied = 0;
        strcpy(parkingLot[slot - 1].regNumber, "");
        parkingLot[slot - 1].arrivalTime = 0;
    }
    else {
        printf("Slot %d is already empty.\n", slot);
    }
}

void displayOccupancy() {
    printf("\n--- Parking Lot Status ---\n");
    int emptyCount = 0;
    for (int i = 0; i < MAX_SLOTS; i++) {
        if (parkingLot[i].occupied) {
            printf("Slot %d: %s (Parked at %s)\n",parkingLot[i].slotNumber, parkingLot[i].regNumber,ctime(&parkingLot[i].arrivalTime));
        }
        else {
            printf("Slot %d: [Empty]\n", parkingLot[i].slotNumber);
            emptyCount++;
        }
    }
    if (emptyCount == MAX_SLOTS) {
        printf("Parking lot is empty.\n");
    }
    printf("---------------------------\n");
}

void searchVehicle() {
    char regNum[REG_NO_LEN];
    printf("Enter registration number to search: ");
    scanf("%s", regNum);

    for (int i = 0; i < MAX_SLOTS; i++) {
        if (parkingLot[i].occupied && strcmp(parkingLot[i].regNumber, regNum) == 0) {
            printf("Vehicle %s is parked at slot %d (Parked at %s).\n", regNum, parkingLot[i].slotNumber,ctime(&parkingLot[i].arrivalTime));
            return;
        }
    }
    printf("Vehicle with registration number %s not found.\n", regNum);
}

int main() {
    int choice;
    initializeSlots();

    while (1) {
        printf("\n--- Parking Lot Management ---\n");
        printf("1. Park Vehicle\n");
        printf("2. Remove Vehicle\n");
        printf("3. Display Occupancy\n");
        printf("4. Search Vehicle\n");
        printf("5. Exit\n");
        printf("Choose an option: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                parkVehicle();
                break;
            case 2:
                removeVehicle();
                break;
            case 3:
                displayOccupancy();
                break;
            case 4:
                searchVehicle();
                break;
            case 5:
                printf("Exiting system.\n");
                exit(0);
            default:
                printf("Invalid option. Try again.\n");
        }
    }
    return 0;
}