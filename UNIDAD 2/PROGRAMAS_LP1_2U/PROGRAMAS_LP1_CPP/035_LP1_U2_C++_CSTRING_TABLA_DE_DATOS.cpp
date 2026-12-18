#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre[30];
    char apellidoPaterno[30];
    char apellidoMaterno[30];
    double nota;
    int edad;

    cout << "Nombre: ";
    cin.getline(nombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(apellidoPaterno, 30);

    cout << "Apellido materno: ";
    cin.getline(apellidoMaterno, 30);

    cout << "Nota: ";
    cin >> nota;

 	cout << "Edad: ";
    cin >> edad;
    
    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\t\tEdad\n";
    cout << nombre << "\t" << apellidoPaterno << "\t" << apellidoMaterno << "\t" << nota << "\t\t" << edad << "\n";

    return 0;
}