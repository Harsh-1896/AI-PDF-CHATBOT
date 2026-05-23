#include<iostream>
#include<vector>
using namespace std;
int main(){
 vector<int>arr={1,4,3,9,2};
 int largest=arr[0];
    for(int i=1;i<arr.size();i++){
        if(arr[i]>largest){
            largest=arr[i];} }

cout<<"largest element is "<<largest<<endl;
int largest_index=0;
for(int i=1;i<arr.size();i++){
    if(arr[i]>arr[largest_index]){
        largest_index=i;
    }
}


arr.erase(arr.begin()+largest_index);

    int second_largest=arr[0];
    for(int i=1;i<arr.size();i++){
        if(arr[i]>second_largest){
            second_largest=arr[i];} }

cout<<"second largest element is "<<second_largest<<endl;
return 0;
}
    
    