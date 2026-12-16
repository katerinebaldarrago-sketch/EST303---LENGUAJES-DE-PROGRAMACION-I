#include <iostream>

using namespace std;

int main() {
    int arr[] = {8, 3, 6, 2, 5};
    int n = sizeof(arr) / sizeof(arr[0]);

    cout << "ORDENAMIENTO POR SELECCION (SELECTION SORT) " << endl;
    cout << "Arreglo original: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }

    for (int i = 0; i < n - 1; i++) {
        int min_index = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_index]) {
                min_index = j;
            }
        }

        if (min_index != i) {
            int aux = arr[i];
            arr[i] = arr[min_index];
            arr[min_index] = aux;
        }

        cout << "\nPaso " << (i + 1) << ": ";
        for (int k = 0; k < n; k++) {
            cout << arr[k] << " ";
        }
        cout << endl;
    }

    cout << "Arreglo ordenado: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    cout << endl;

    return 0;
}