// [CORREGIDO] las variables 'nom', 'pat' y 'mat' no existian; se usan nombre, apPaterno y apMaterno (no compilaba)
#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre[30];
    char apPaterno[30];
    char apMaterno[30];
    double nota;

    cout << "Nombre: ";
    cin.getline(nombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(apPaterno, 30);

    cout << "Apellido materno: ";
    cin.getline(apMaterno, 30);

    cout << "Nota: ";
    cin >> nota;

    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\n";
    cout << nombre << "\t\t" << apPaterno << "\t\t" << apMaterno << "\t\t" << nota << "\n";

    return 0;
}