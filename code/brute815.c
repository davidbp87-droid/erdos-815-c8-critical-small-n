/* Independent brute force, n=8: enumerate all graphs with 14 edges,
   count degree-3-critical ones and C8-free critical ones. */
#include <stdio.h>
#include <string.h>
int eu[28], ev[28], adj[8];
long long total=0, crit=0, crit_noC8=0;
int hasC8(void){
  /* permutations of 1..7 with first vertex 0, direction break */
  int p[7]={1,2,3,4,5,6,7};
  while(1){
    if(p[0]<p[6]){
      int cyc[8]={0,p[0],p[1],p[2],p[3],p[4],p[5],p[6]}, ok=1;
      for(int i=0;i<8;i++) if(!(adj[cyc[i]]>>cyc[(i+1)%8]&1)){ok=0;break;}
      if(ok) return 1;
    }
    int i=5; while(i>=0 && p[i]>p[i+1]) i--;
    if(i<0) break;
    int j=6; while(p[j]<p[i]) j--;
    int t=p[i];p[i]=p[j];p[j]=t;
    for(int a=i+1,b=6;a<b;a++,b--){t=p[a];p[a]=p[b];p[b]=t;}
  }
  return 0;
}
int critical(void){
  for(int v=0;v<8;v++){int d=__builtin_popcount(adj[v]); if(d<3) return 0;}
  for(int mask=1;mask<255;mask++){
    int all=1;
    for(int v=0;v<8;v++) if(mask>>v&1){
      if(__builtin_popcount(adj[v]&mask)<3){all=0;break;}
    }
    if(all) return 0;
  }
  return 1;
}
void rec(int idx,int chosen){
  if(chosen==14){ total++;
    if(critical()){ crit++; if(!hasC8()) crit_noC8++; }
    return; }
  if(idx==28) return;
  if(28-idx < 14-chosen) return;
  adj[eu[idx]]|=1<<ev[idx]; adj[ev[idx]]|=1<<eu[idx];
  rec(idx+1,chosen+1);
  adj[eu[idx]]&=~(1<<ev[idx]); adj[ev[idx]]&=~(1<<eu[idx]);
  rec(idx+1,chosen);
}
int main(void){
  int i=0;
  for(int a=0;a<8;a++) for(int b=a+1;b<8;b++){eu[i]=a;ev[i]=b;i++;}
  memset(adj,0,sizeof adj);
  rec(0,0);
  printf("graphs14=%lld critical=%lld critical_C8free=%lld\n",total,crit,crit_noC8);
  return crit_noC8==0?0:1;
}
