#include <iostream>

using namespace std;

int main()
{
    cout<<"Hello World"<<endl;
    string texto;
    cout<<"Escriba una frase: "<<endl;
    getline(cin,texto);
    int vocales=0, conosonantes=0, digitos=0, espaios=0;
    for(char c : texto){
        char m=tolower(c);
        if(isalpha(c)){
            if( m=='a' || m=='e' || m=='i' || m=='o' || m=='u')
                vocales++;
            else
                conosonantes++;
        }
    }
    cout<<"Vocales "<<vocales<<endl;
    cout<<"Conosonantes "<<conosonantes<<endl;

    return 0;
}