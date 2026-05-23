#include<iostream>
using namespace std;
#include<vector>
int main(){
    int current_sum=0;
    int max_sum=-2319282;
    vector<int>arr={-2,-3,-7,2,-10,-4};
    for(int i=0;i<arr.size();i++){
        current_sum+=arr[i];
        max_sum=max(max_sum,current_sum);
        if(current_sum<0){
            current_sum=0;
        } 
        else if(current_sum<0 && max_sum<0){
            max_sum=max(max_sum,current_sum);
        }}
cout<<"maximum sum is "<<max_sum<<endl;
return 0;
    }