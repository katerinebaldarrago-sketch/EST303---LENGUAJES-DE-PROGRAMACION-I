#include <iostream>

using namespace std;

long long esc(int n) {
    if (n == 1) {
        return 1;
    }
    if (n == 2) {
        return 2;
    }
    return esc(n - 1) + esc(n - 2);
}

int main() {
    int n;
    cout << "Ingresa el valor de n: ";
    cin >> n;

    if (n <= 0) {
        cout << "Por favor, ingresa un numero entero positivo." << endl;
        return 1;
    }

    cout << "Resultado: " << esc(n) << endl;
    return 0;
}