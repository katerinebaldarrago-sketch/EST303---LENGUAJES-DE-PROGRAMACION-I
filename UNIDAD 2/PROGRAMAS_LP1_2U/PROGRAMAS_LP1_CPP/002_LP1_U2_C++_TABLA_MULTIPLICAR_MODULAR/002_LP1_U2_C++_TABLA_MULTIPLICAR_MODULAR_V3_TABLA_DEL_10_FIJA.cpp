#include <iostream>
using namespace std;

int calcularTabla(int n);

int main()
{
    cout << "TABLA DE MULTIPLICAR DEL 10" << endl;
    calcularTabla(10);
    return 0;
}

int calcularTabla(int n)
{
    for (int i = 1; i <= 10; i++)
    {
        cout << n << " x " << i << " = " << n * i << endl;
    }
    return 0;
}