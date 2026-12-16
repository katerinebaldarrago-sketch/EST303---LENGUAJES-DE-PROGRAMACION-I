#include <iostream>

using namespace std;

int main() {
    int n;
	int arr[100];
    cout << "Cuantos numeros quieres ordenar:  ";
    cin >> n;

    cout << "Ingresa los numeros:\n";
    for (int i = 0; i < n; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> arr[i];
    }
    for (int i = 0; i < n - 1; i++) {
        int pos_menor = i;

        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[pos_menor]) {
                pos_menor = j;
            }
        }

        if (pos_menor != i) {
            int aux = arr[i];
            arr[i] = arr[pos_menor];
            arr[pos_menor] = aux;
        }
    }
    cout << "\nEl arreglo ordenado es: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    return 0;
}