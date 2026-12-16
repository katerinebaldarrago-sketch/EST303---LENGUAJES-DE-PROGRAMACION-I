#include <iostream>
using namespace std;

int a, b;

void calcular(int, int);

int main() {
    cout << "ingrese a: ";
    cin >> a;
    cout << "ingrese b: ";
    cin >> b;
    
    calcular(a, b);
    
    return 0;
}

void calcular(int a, int b){
    cout << "Suma: " << a + b << endl;
    cout << "Resta: " << a - b << endl;
    cout << "Multiplicacion: " << a * b << endl;
    cout << "Division: " << a / b << endl;
}