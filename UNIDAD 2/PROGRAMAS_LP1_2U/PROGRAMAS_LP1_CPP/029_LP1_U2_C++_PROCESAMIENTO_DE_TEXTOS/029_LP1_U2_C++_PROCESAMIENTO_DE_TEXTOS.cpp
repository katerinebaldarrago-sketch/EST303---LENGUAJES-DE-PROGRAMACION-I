#include <iostream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    string nombre;
    int edad;

    cout << "Ingresa tu edad : ";
    cin >> edad;

    cout << "Ingresa tu nombre completo : ";
    getline(cin >> ws, nombre);

    cout << "Hola " << nombre << " tienes " << edad << " años" << endl;

    return 0;
}