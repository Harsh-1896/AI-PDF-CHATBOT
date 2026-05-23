#include<iostream>
#include<vector>
using namespace std;
bool array(vector<int>& arr){
   
    int n=arr.size();
    for(int i=0;i<n;i++){
        if(arr[i]<=arr[i+1]){
            return true;
        }
        else{
        return false;
    }
}}

int main(){
    vector<int>arr={1,2,3,4,1};
    int func=array(arr);
    cout<<func<<endl;
    return 0;
}