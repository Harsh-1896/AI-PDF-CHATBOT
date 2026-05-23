#include<iostream>
#include<vector>
using namespace std;

int maxprofit(vector<int>&prices){
 int maxprofit=0;
 int minprice=INT16_MAX;
 
 int n=prices.size();
 for(int i=0;i<n;i++){
   int bestbuy=prices[i];
   minprice=min(minprice,bestbuy);
   maxprofit=max(prices[i]-minprice,maxprofit);

 }return maxprofit;
}
int main(){
   vector<int>prices={1,5,4,6,3,2};
   cout<<maxprofit(prices)<<endl;

}