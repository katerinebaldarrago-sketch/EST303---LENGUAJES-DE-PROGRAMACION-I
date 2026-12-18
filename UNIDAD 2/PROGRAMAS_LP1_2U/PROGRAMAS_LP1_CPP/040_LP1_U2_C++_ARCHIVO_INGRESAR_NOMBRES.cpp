#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    int cantidad;
    cout << "Cuantos nombres deseas ingresar?: ";
    cin >> cantidad;
    cin.ignore(); 

    ofstream salida("notas.txt");
    if (!salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    string nombre;
    for (int i = 1; i <= cantidad; i++) {
        cout << "Nombre " << i << ": ";
        getline(cin, nombre);
        salida << nombre << endl;
    }
    salida.close();

    ifstream entrada("notas.txt");
    if (!entrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string linea;
    int numLin = 1;
    
    while (getline(entrada, linea)) {
        cout << "Linea " << numLin << ": " << linea << endl;
        numLin++;
    }
    entrada.close();

    return 0;
}