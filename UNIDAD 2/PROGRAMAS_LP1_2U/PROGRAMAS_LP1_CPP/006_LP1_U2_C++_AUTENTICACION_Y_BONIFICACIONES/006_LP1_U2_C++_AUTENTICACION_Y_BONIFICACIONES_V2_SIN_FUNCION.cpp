// [CORREGIDO] variable 'porcentaje' no existe, se usa 'pct' (no compilaba)
#include <iostream>
#include <iomanip>

using namespace std;

int main() {
    float sueldoBase, bono, sueldoNeto, pct = 0.0;
    int antiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> sueldoBase;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> antiguedad;

    if (antiguedad >= 10) 
        pct = 0.15;
    else if (antiguedad >= 5)  
        pct = 0.10;
    else if (antiguedad >= 1) 
        pct = 0.05;
    else 
        pct = 0.0;

    bono = sueldoBase * pct;
    sueldoNeto = sueldoBase + bono;
    
    cout << fixed << setprecision(2);
    cout << endl;
    cout << "Sueldo base: S/ " << sueldoBase << endl;
    cout << "Bono asignado (" << (pct * 100) << "%): S/ " << bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << sueldoNeto << endl;

    return 0;
}