#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

int S(int n) {
    if (n < 10) {
        return n;
    }
    return S(S(n / 10) + (n % 10));
}

int trazaS(int n, int &paso, const string &origenSuma = "") {
    int pasoActual = ++paso;

    string llamada = "S(" + to_string(n) + ")";
    if (!origenSuma.empty()) {
        llamada += " <- " + origenSuma;
    }

    if (n < 10) {
        string queHace = "Devuelve " + to_string(n);
        cout << left
             << setw(6) << pasoActual
             << setw(20) << llamada
             << setw(10) << "Si"
             << setw(8) << "-"
             << setw(8) << "-"
             << setw(52) << queHace
             << n << "\n";
        return n;
    }

    int cociente = n / 10;
    int residuo = n % 10;

    ostringstream desc;
    desc << "S(S(" << cociente << ") + " << residuo
         << ") -> primero se resuelve lo de adentro: S(" << cociente << ")";

    cout << left
         << setw(6) << pasoActual
         << setw(20) << llamada
         << setw(10) << "No"
         << setw(8) << cociente
         << setw(8) << residuo
         << setw(52) << desc.str()
         << "Esperar\n";

    int valInterno = trazaS(cociente, paso, "");

    int suma = valInterno + residuo;
    string etiqueta = to_string(valInterno) + " + " + to_string(residuo);
    return trazaS(suma, paso, etiqueta);
}

int main() {
    int n;
    cout << "Ingresa un numero entero positivo: ";
    if (!(cin >> n) || n < 0) {
        cout << "Entrada invalida.\n";
        return 1;
    }

    cout << "\nPRUEBA DE ESCRITORIO\n";
    cout << left
         << setw(6) << "Paso"
         << setw(20) << "Llamada"
         << setw(10) << "n < 10?"
         << setw(8) << "n / 10"
         << setw(8) << "n % 10"
         << setw(52) << "Que hace?"
         << "Resultado\n";

    int paso = 0;
    int resultado = trazaS(n, paso);

    cout << "Resultado final de S(" << n << ") = " << resultado << " (Pasos: " << paso << ")\n";

    return 0;
}