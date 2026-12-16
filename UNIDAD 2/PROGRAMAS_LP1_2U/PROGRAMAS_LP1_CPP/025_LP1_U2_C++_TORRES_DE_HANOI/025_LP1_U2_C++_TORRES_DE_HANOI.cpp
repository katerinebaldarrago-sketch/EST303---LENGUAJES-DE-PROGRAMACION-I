
#include <iostream>
using namespace std;

void Hanoi(int n, char A, char B, char C) {
    if (n == 1) {
        cout << "Mover disco 1 de " << A
             << " hacia " << C << endl;
    }
    else {
        Hanoi(n - 1, A, C, B);

        cout << "Mover disco " << n << " de "
             << A << " hacia " << C << endl;

        Hanoi(n - 1, B, A, C);
    }
}

int main() {
    int n;

    cout << "TORRES DE HANOI" << endl;
    cout << "Ingrese el numero de discos: ";
    cin >> n;

    Hanoi(n, 'A', 'B', 'C');

    cout << "Total de movimientos: "
         << (1 << n) - 1 << endl;

    return 0;
}
