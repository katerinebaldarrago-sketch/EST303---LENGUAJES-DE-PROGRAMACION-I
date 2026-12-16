#include <iostream>
#include <string>

using namespace std;

int main()
{
    std::cout << "Hello World" << endl;
    string correo = "katerinebaldarrago@unap.edu.pe";

    cout << "Longitud: " << correo.length() << endl;
    cout << "Primer Caracter: " << correo[0] << endl;
    cout << "Ultimo Caracter: " << correo[correo.length() - 1] << endl;

    size_t pos = correo.find('@');
    if (pos != string::npos) {
        string usuario = correo.substr(0, pos);
        string dominio = correo.substr(pos + 1);
        cout << "Usuario: " << usuario << endl;
        cout << "Dominio: " << dominio << endl;
    }

    return 0;
}