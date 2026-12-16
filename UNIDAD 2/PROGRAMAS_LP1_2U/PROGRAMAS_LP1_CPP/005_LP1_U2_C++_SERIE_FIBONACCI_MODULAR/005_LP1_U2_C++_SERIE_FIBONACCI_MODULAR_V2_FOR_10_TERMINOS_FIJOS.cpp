#include <iostream>
using namespace std;

int calcularF(int n);

int main()
{
    cout << "SERIE FIBONACCI" << endl;
	calcularF(10);
    cout << "La serie Fibonacci de los primeros 10 numeros es: " << endl;
    
    return 0;
}

int calcularF(int n)
{
    int a = 0, b = 1, c;
    for (int i = 1; i <= n; i++){
        cout << a << " ";
        c = a + b;
        a = b;
        b = c;
    }
    return 0;
}