#include <iostream>

using namespace std;
int main() {
    int n, buscar;
    int arreglo[100]; 
    cout << "Ingrese la cantidad de numeros a ingresar: ";
    cin >> n;
    cout << "Ingrese los " << n << " numeros:" << endl;
    for (int i = 0; i < n; i++) {
        cout << "Numero [" << i<< "]: ";
        cin >> arreglo[i];
    }
    cout << "\nIngrese el numero que va a buscar: ";
    cin >> buscar;
    cout << "Arreglo ingresado: [";
    for (int i = 0; i < n; i++) {
        cout << arreglo[i];
        if (i < n - 1)
            cout << ", ";
    }
    cout << "]" << endl;
    cout << "Buscar: " << buscar << endl << endl;
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int encontrado = 0;
    for (int i = 0; i < n; i++) {
        int iteracion = i + 1;
        if (arreglo[i] == buscar) {
            cout << iteracion << "\t\t " << i << "\t " << arreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << iteracion << endl;
            cout << "contenido: " << arreglo[i] << endl;
            encontrado = 1;
            break;
        } else 
            cout << iteracion << "\t\t " << i << "\t " << arreglo[i] << "\t\t No" << endl;
    }
    if (encontrado == 0)
        cout << endl << "El numero " << buscar << " no se encuentra en el arreglo." << endl;
    return 0;
}