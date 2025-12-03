#include <iostream>
using namespace std;

int main() {
    // Define variables
    double num1 = 15;
    double num2 = 5;
    char op = '*';   // Choose between +, -, *, /

    double result;

    // Calculator logic
    if (op == '+') {
        result = num1 + num2;
        cout << "Result: " << result << endl;
    }
    else if (op == '-') {
        result = num1 - num2;
        cout << "Result: " << result << endl;
    }
    else if (op == '*') {
        result = num1 * num2;
        cout << "Result: " << result << endl;
    }
    else if (op == '/') {
        if (num2 != 0) {
            result = num1 / num2;
            cout << "Result: " << result << endl;
        } else {
            cout << "Error: Cannot divide by zero!" << endl;
        }
    }
    else {
        cout << "Invalid operator!" << endl;
    }

    return 0;
}
