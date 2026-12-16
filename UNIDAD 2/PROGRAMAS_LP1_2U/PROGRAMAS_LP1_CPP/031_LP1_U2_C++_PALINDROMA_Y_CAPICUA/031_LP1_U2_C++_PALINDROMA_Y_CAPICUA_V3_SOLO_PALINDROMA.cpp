#include <iostream>
#include <string>

using namespace std;

int main() {
    string frase, limpia = "", invertida = "";
    cout << "Escriba una frase: ";
    getline(cin, frase);

    for (int i = 0; i < frase.length(); i++) {
        if (frase[i] != ' ') {
            limpia += tolower(frase[i]);
        }
    }

    for (int i = limpia.length() - 1; i >= 0; i--) {
        invertida += limpia[i];
    }

    if (limpia == invertida) {
        cout << "Es palindroma" << endl;
    } else {
        cout << "No es palindroma" << endl;
    }

    return 0;
}