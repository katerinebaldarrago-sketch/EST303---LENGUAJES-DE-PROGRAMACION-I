#include <iostream>
using namespace std;

int main() {
    int n, i, limite, total=0, bajoLimite=0;
    int stock[20], mayor, menor, posMayor=0, posMenor=0;

    do {
    	cout << "GESTION DEL STOCK DE UN CONJUNTO DE N PRODUCTOS (N ingresado por el usuario, entre 1 y 20)" << endl;
        cout<<"Ingrese la cantidad de productos (1-20): ";
        cin>>n;
        if(n<1 || n>20)
            cout<<"Error: N debe estar entre 1 y 20.\n";
    } while(n<1 || n>20);

    cout<<"\n";

    for(i=0;i<n;i++) {
        do {
            cout<<"Unidades del producto "<<i+1<<": ";
            cin>>stock[i];
            if(stock[i]<0)
                cout<<"Error: las unidades no pueden ser negativas.\n";
        } while(stock[i]<0);
    }

    do {
        cout<<"\nIngrese el limite minimo de stock (L): "; cin >> limite;
        if(limite<0)
            cout<<"Error: el limite no puede ser negativo.\n";
    } while(limite<0);

    mayor=stock[0];
    menor=stock[0];

    for(i=0;i<n;i++) {
        total+=stock[i];

        if(stock[i]>mayor) {
            mayor=stock[i];
            posMayor=i;
        }

        if(stock[i]<menor) {
            menor=stock[i];
            posMenor=i;
        }

        if(stock[i]<limite)
            bajoLimite++;
    }

    cout<<"\n--- REPORTE DE INVENTARIO ---\n";
    cout<<"Total en existencia:\t"<<total<<" unidades\n";
    cout<<"Mayor stock:\t\tProducto "<<posMayor+1<<" (indice "<<posMayor+1<<") con "<<mayor<<" unidades\n";
    cout<<"Menor stock:\t\tProducto "<<posMenor+1<<" (indice "<<posMenor+1<<") con "<<menor<<" unidades\n";
    cout<<"Productos bajo L="<<limite<<":\t"<<bajoLimite<<"\n";

    if(bajoLimite>0)
        cout<<"\nALERTA: hay "<<bajoLimite<<" producto(s) que requieren reabastecimiento.\n";
    else
        cout<<"\nTodos los productos cumplen con el stock minimo.\n";

    return 0;
}
