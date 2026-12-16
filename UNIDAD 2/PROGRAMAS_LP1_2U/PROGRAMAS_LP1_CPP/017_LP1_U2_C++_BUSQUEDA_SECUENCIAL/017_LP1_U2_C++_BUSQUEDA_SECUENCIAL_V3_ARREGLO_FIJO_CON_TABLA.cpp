#include <iostream>

using namespace std;

int main() {
    int arreglo[5] = {64, 25, 12, 22, 11};
    int buscar;
    cout << "BUSQUEDA SECUENCIAL" << endl;
    cout << "Ingrese el numero que desea buscar: ";
    cin >> buscar;
    cout << "Arreglo: [64, 25, 12, 22, 11]" << endl;
    cout << "Buscar: " << buscar << endl << endl;
    
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int encontrado = 0; 
    for (int i = 0; i < 5; i++) {
        int iteracion = i + 1;
        
        if (arreglo[i] == buscar) {
            cout << iteracion << "\t\t " << i << "\t " << arreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << iteracion << endl;
            cout << "contenido: " << arreglo[i] << endl;
            encontrado = 1; 
            break;
        } else {
            cout << iteracion << "\t\t " << i << "\t " << arreglo[i] << "\t\t No" << endl;
        }
    }
    if (encontrado == 0) {
        cout << endl << "El numero " << buscar << " no se encuentra en el arreglo." << endl;
    }
    
    return 0;
}