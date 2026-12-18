#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>

using namespace std;

int main() {
    int cantidad;
    cout << "Cuantos registros deseas guardar?: ";
    cin >> cantidad;
    cin.ignore();

    ofstream archivo("notas.txt");
    if (!archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string nombres, aPaterno, aMaterno;
    int edad;
    double nota;

    // Escribimos la cabecera alineada en notas.txt
    archivo << left << setw(15) << "Nombres"
            << left << setw(15) << "A. paterno"
            << left << setw(15) << "A. Materno"
            << left << setw(8)  << "Edad"
            << left << setw(8)  << "Nota" << endl;
    archivo << "-------------------------------------------------------------" << endl;

    for (int i = 1; i <= cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        cout << "Nombres: ";
        getline(cin, nombres);
        cout << "A. paterno: ";
        getline(cin, aPaterno);
        cout << "A. Materno: ";
        getline(cin, aMaterno);
        cout << "Edad: ";
        cin >> edad;
        cout << "Nota: ";
        cin >> nota;
        cin.ignore();

        archivo << left << setw(15) << nombres
                << left << setw(15) << aPaterno
                << left << setw(15) << aMaterno
                << left << setw(8)  << edad
                << left << setw(8)  << nota << endl;
    }

    archivo.close();

    // Leer e imprimir en consola tal como quedo guardado en notas.txt
    ifstream lectura("notas.txt");
    if (!lectura) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string linea;
    cout << "\n--- Contenido guardado en notas.txt ---\n" << endl;
    while (getline(lectura, linea)) {
        cout << linea << endl;
    }

    lectura.close();
    return 0;
}