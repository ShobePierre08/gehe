#include <iostream>
using namespace std;

int main() {
    int size;

    cout << "Enter size of the square: ";
    cin >> size;

    // Outer loop = rows
    for (int i = 0; i < size; i++) {

        // Inner loop = columns
        for (int j = 0; j < size; j++) {
            cout << "* ";
        }

        cout << endl; // Move to next row
    }

    return 0;
}
