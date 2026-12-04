#include <vector>
#include <iostream>
int main(){std::vector<int> latency{1,3,1,2,1},ready; unsigned retired=0,issued=0; int cycle=0,width=2; while(retired<latency.size()){++cycle; for(int i=0;i<width && retired<issued && ready[retired]<=cycle;++i)++retired; for(int i=0;i<width && issued<latency.size();++i)ready.push_back(cycle+latency[issued++]);} std::cout<<"cycles "<<cycle<<" IPC "<<double(retired)/cycle<<"\n";}
