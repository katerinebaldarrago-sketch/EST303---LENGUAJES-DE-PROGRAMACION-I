#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    ofstream salida("notas.txt");
    if (!salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    salida << "Lidia 20" << endl;
    salida << "Juan Carlos 19" << endl;
    salida << "Leo 16" << endl;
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