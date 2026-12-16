#include <iostream>

using namespace std;

int main() {
    int numeros[5] = {64, 25, 12, 22, 11};

    cout << "Números almacenados en un array = [";
    for (int i = 0; i < 5; i++) {
        cout << numeros[i];
        if (i < 4) {
            cout << ", ";
        }
    }
    cout << "]" << endl;

    cout << "\nPrueba de escritorio\n" << endl;
    cout << "Indices : numeros [0] = " << numeros[0] << ", numeros [1] = " << numeros[1] << ", numeros [2] = " << numeros[2] << ", numeros [3] = " << numeros[3] << ". numeros [4] = " << numeros[4] << endl << endl;

    for (int i = 0; i < 4; i++) {
        cout << "Pasada " << i + 1 << " (i = " << i << "), j varia de 0 a " << 3 - i << ":" << endl << endl;
        
        for (int j = 0; j < 4 - i; j++) {
            cout << "j = " << j << ": " << numeros[j] << " > " << numeros[j + 1] << "? ";
            if (numeros[j] > numeros[j + 1]) {
                cout << "Si. Intercambio -> [";
                int aux = numeros[j];
                numeros[j] = numeros[j + 1];
                numeros[j + 1] = aux;
                
                for (int k = 0; k < 5; k++) {
                    cout << numeros[k];
                    if (k < 4) {
                        cout << ", ";
                    }
                }
                cout << "]" << endl << endl;
            } else {
                cout << "No." << endl << endl;
            }
        }
        
        cout << "Resultado: [";
        for (int k = 0; k < 5; k++) {
            cout << numeros[k];
            if (k < 4) {
                cout << ", ";
            }
        }
        cout << "]" << endl << endl;
    }

    cout << "Resultado final: [";
    for (int i = 0; i < 5; i++) {
        cout << numeros[i];
        if (i < 4) {
            cout << ", ";
        }
    }
    cout << "]" << endl;

    return 0;
}