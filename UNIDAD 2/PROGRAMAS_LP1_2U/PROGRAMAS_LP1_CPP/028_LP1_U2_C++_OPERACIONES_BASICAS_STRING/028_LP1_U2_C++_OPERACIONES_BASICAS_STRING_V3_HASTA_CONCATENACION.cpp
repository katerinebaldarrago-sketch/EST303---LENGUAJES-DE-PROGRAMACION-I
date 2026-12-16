#include <iostream>
using namespace std;
int main()
{
cout<< "hello word" <<endl;
string correo="katerinebaldarrago@unap.edu.pe";
cout<<"longitud: "<<correo.length()<<endl;
cout<<"primer caracter "<<correo[0]<<endl;
cout<<"ultimo caracter "<<correo[correo.length()-1]<<endl;
size_t pos=correo.find('@');
if(pos!=string::npos) {
	string usuario=correo.substr(0,pos);
	string dominio=correo.substr(pos+1);
	cout<<"usuario: "<<usuario<<endl;
	cout<<"dominio: "<<dominio<<endl;
}
string saludo="hello";
saludo= saludo+','+"mundo";
saludo +="!";
cout<<saludo<<endl;
	return 0;
}