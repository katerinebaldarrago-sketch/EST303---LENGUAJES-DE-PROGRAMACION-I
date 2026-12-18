#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ofstream salida("notas.txt");
    if (!salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    salida << "Licia 20" << endl;
    salida << "Juan Carlos 19" << endl;
    salida << "Jose 15" << endl;
    salida.close();

    // Leer el archivo linea por linea
    ifstream entrada("notas.txt");
    string linea;
    if (!entrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    while (getline(entrada, linea)) {
        cout << linea << endl;
    }
    entrada.close();

    return 0;
}