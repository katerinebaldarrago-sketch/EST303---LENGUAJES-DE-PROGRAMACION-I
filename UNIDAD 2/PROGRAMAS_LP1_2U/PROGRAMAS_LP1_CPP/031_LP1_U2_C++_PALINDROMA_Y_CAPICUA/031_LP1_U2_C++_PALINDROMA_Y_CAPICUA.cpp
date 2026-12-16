#include <iostream>
#include <string>
#include <vector>
#include <cctype>
#include <algorithm>

using namespace std;

bool esPalindromoTexto(const string& texto) {
    string limpio;

    for (unsigned char c : texto) {
        if (isalnum(c)) {
            limpio += static_cast<char>(tolower(c));
        }
    }

    string invertido = limpio;
    reverse(invertido.begin(), invertido.end());

    return !limpio.empty() && limpio == invertido;
}

bool esNumeroCapicua(const string& digitos) {
    if (digitos.empty()) return false;
    string inv = digitos;
    reverse(inv.begin(), inv.end());
    return digitos == inv;
}

vector<string> obtenerCapicuas(const string& texto) {
    vector<string> capicuas;
    string actual;

    for (unsigned char c : texto) {
        if (isdigit(c)) {
            actual += static_cast<char>(c);
        } else {
            if (!actual.empty()) {
                if (esNumeroCapicua(actual)) {
                    capicuas.push_back(actual);
                }
                actual.clear();
            }
        }
    }

    // Revisar si el texto terminó con un número
    if (!actual.empty() && esNumeroCapicua(actual)) {
        capicuas.push_back(actual);
    }

    return capicuas;
}

int main() {
    string texto;
    cout << "Escriba un texto (puede incluir palabras y numeros): ";
    getline(cin, texto);

    if (esPalindromoTexto(texto)) {
        cout << "El texto completo ES un palindromo.\n";
    } else {
        cout << "El texto completo NO es un palindromo.\n";
    }

    vector<string> capicuas = obtenerCapicuas(texto);
    if (!capicuas.empty()) {
        cout << "Numeros capicua encontrados: ";
        for (size_t i = 0; i < capicuas.size(); ++i) {
            cout << capicuas[i] << (i + 1 < capicuas.size() ? ", " : "\n");
        }
    } else {
        cout << "No se encontraron numeros capicua.\n";
    }

    return 0;
}