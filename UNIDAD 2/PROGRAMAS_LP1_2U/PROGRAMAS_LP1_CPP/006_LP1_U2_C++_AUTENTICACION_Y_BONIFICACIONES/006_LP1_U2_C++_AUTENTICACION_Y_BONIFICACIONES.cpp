#include <iostream>
#include <iomanip>
using namespace std;

float obtenerPorcentaje(int antiguedad) {
    if (antiguedad >= 10) return 0.15;
    if (antiguedad >= 5)  return 0.10;
    if (antiguedad >= 1)  return 0.05;
    return 0.0;
}

int main() {
    float sueldoBase, pct, bono;
    int antiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> sueldoBase;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> antiguedad;

    pct = obtenerPorcentaje(antiguedad);
    bono = sueldoBase * pct;

    cout << fixed << setprecision(2) << endl;
    cout << "Sueldo base: S/ " << sueldoBase << endl;
    cout << "Bono asignado (" << (pct * 100) << "%): S/ " << bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << sueldoBase + bono << endl;

    return 0;
}