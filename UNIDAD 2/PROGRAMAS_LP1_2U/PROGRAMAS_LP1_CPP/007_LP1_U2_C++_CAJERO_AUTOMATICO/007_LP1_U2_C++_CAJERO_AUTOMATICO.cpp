#include <iostream>
#include <iomanip>

using namespace std;

void retiro(float & saldo) {
    float monto;
	cout << "CAJERO UTOMATICO" << endl;
    cout << "Ingrese el monto a retirar: S/ ";
    cin >> monto;
    
    if (monto <= 0) {
        cout << "Error: El monto debe ser mayor a 0.\n";
    } else if (monto > saldo) {
        cout << "Error: Fondos insuficientes. Saldo disponible: S/ " << saldo << "\n";
    } else {
        saldo -= monto;
        cout << "Retiro exitoso. Nuevo saldo: S/ " << saldo << "\n";
    }
}
int main() {
	float saldo = 2000.00f;
	int opcion;
    cout << fixed << setprecision(2);
	cout << "CAJERO AUTOMATICO" << endl;
    while (true) {
        cout << "\n[1] Consultar saldo\n[2] Retirar dinero\n[3] Salir\nElija una opcion: ";
        cin >> opcion;
        if (opcion == 1)
            cout << "Su saldo actual es: S/ " << saldo << "\n";
        else if (opcion == 2) 
            retiro(saldo);
        else if (opcion == 3) 
            cout << "Hasta luego!\n";
            break;
    }
    return 0;
}