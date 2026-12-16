//Problema: "El ranking del primer examen"
#include <iostream>
#include <string>
using namespace std;

const int N=8;
const int NOTA_APROBATORIA=11;

void bubbleSort(int v[], int n, long &comparaciones, long &intercambios, int &pasadas) {
    int i=0;
    bool huboCambio;

    comparaciones=0;
    intercambios=0;
    pasadas=0;

    do {
        huboCambio=false;
        pasadas++;

        for(int j=0;j<n-1-i;j++) {
            comparaciones++;

            if(v[j]<v[j+1]) {
                int aux=v[j];
                v[j]=v[j+1];
                v[j+1]=aux;

                intercambios++;
                huboCambio=true;
            }
        }

        i++;
    } while(huboCambio && i<n-1);
}

void mostrarNotas(int v[], int n) {
    for(int i=0;i<n;i++)
        cout<<v[i]<<" ";

    cout<<"\n";
}

void mostrarRanking(int v[], int n) {
    cout<<"Puesto\tNota\tEstado\n";
    cout<<"------\t----\t------\n";

    for(int i=0;i<n;i++) {
        cout<<i+1<<"\t"<<v[i]<<"\t";

        if(v[i]>=NOTA_APROBATORIA)
            cout<<"Aprobado";
        else
            cout<<"Desaprobado";

        cout<<"\n";
    }
}

void analizar(string titulo, int original[], int n, long &comparaciones, long &intercambios, int &pasadas) {
    int v[N];
    int aprobados=0;
    double suma=0;

    for(int i=0;i<n;i++)
        v[i]=original[i];

    cout<<titulo<<"\n";

    cout<<"Notas antes de ordenar: ";
    mostrarNotas(v,n);
    cout<<"\n";

    bubbleSort(v,n,comparaciones,intercambios,pasadas);

    cout<<"RANKING (mayor a menor)\n";
    mostrarRanking(v,n);
    cout<<"\n";

    for(int i=0;i<n;i++) {
        suma=suma+v[i];

        if(v[i]>=NOTA_APROBATORIA)
            aprobados++;
    }

    cout<<"Promedio del grupo: "<<suma/n<<"\n";
    cout<<"Aprobaron: "<<aprobados<<" de "<<n<<"\n";
    cout<<"Desaprobaron: "<<n-aprobados<<"\n";
    cout<<"\n";

    cout<<"Comparaciones\tIntercambios\tPasadas\n";
    cout<<comparaciones<<"\t\t"<<intercambios<<"\t\t"<<pasadas<<"\n";
    cout<<"\n";
}

int main() {
    int notas[N]={12,17,9,15,20,11,14,8};
    int mejor[N]={20,17,15,14,12,11,9,8};
    int peor[N]={8,9,11,12,14,15,17,20};

    long comp[3];
    long inter[3];
    int pas[3];

    analizar("ESCENARIO 1: Notas reales del grupo",notas,N,comp[0],inter[0],pas[0]);
    analizar("ESCENARIO 2: Mejor caso (ya ordenadas)",mejor,N,comp[1],inter[1],pas[1]);
    analizar("ESCENARIO 3: Peor caso (al reves)",peor,N,comp[2],inter[2],pas[2]);

    cout<<"TABLA COMPARATIVA\n";
    cout<<"Caso\tComp.\tInterc.\tPasadas\n";
    cout<<"Real\t"<<comp[0]<<"\t"<<inter[0]<<"\t"<<pas[0]<<"\n";
    cout<<"Mejor\t"<<comp[1]<<"\t"<<inter[1]<<"\t"<<pas[1]<<"\n";
    cout<<"Peor\t"<<comp[2]<<"\t"<<inter[2]<<"\t"<<pas[2]<<"\n";

    return 0;
}