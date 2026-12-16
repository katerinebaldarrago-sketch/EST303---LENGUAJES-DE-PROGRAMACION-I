#include <iostream>
#include <string>

using namespace std;

int main() {
    string numero, limpia = "", invertida = "";
    cout << "Escriba un numero: ";
    getline(cin, numero);

    for (int i = 0; i < numero.length(); i++) {
        if (numero[i] != ' ') {
            limpia += numero[i];
        }
    }

    for (int i = limpia.length() - 1; i >= 0; i--) {
        invertida += limpia[i];
    }

    if (limpia == invertida && limpia != "") {
        cout << "Es capicua" << endl;
    } else {
        cout << "No es capicua" << endl;
    }

    return 0;
}