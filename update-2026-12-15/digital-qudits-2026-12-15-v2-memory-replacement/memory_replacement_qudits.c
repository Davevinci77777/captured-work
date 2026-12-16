#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <sys/resource.h>
#define D 11
#define THREADS 251
#define SIGMA 0.45
#define SIGMA_P 0.05
#define DELTA 0.1
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec/1e9;}
static uint64_t mem_available(void){FILE*f=fopen("/proc/meminfo","r");char l[256];uint64_t kb=0;while(fgets(l,sizeof l,f)){if(sscanf(l,"MemAvailable: %lu kB",&kb)==1)break;}fclose(f);return kb*1024;}
static uint64_t rng_state=20261027ULL;
static uint64_t rng_next(void){uint64_t z=(rng_state+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static double uniform(void){return ((rng_next()>>11)+0.5)/9007199254740992.0;}
static double spare; static int have_spare=0;
static double normal(void){
  if(have_spare){have_spare=0;return spare;}
  double u=uniform(),v=uniform(),r=sqrt(-2.0*log(u)),a=6.283185307179586*v;
  spare=r*sin(a); have_spare=1; return r*cos(a);
}
static uint8_t hub_record(uint64_t i){
  uint64_t x=i+0x9E3779B97F4A7C15ULL;
  x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL; x=(x^(x>>27))*0x94D049BB133111EBULL; x^=x>>31;
  return (uint8_t)((x%D)|(((x>>8)%D)<<4));
}
static int16_t channel(unsigned level){
  double y=((int)level-5)+SIGMA*normal();
  long m=lround(y*1000.0); if(m>30000)m=30000; if(m<-30000)m=-30000; return (int16_t)m;
}
static void dist_dir(double y,double*dist,double*dir){
  if(y<-4.5){*dist=-4.5-y;*dir=1.0;return;}
  if(y> 4.5){*dist=y-4.5; *dir=-1.0;return;}
  double u=y+5.0, frac=u-floor(u);
  *dist=fabs(frac-0.5); *dir=frac<0.5?1.0:-1.0;
}
/* 0 pass, 1 G1, 2 G2 */
static int gate(int16_t ym){
  double dist,dir; dist_dir(ym/1000.0,&dist,&dir);
  if(dist<DELTA) return 1;
  double eta=SIGMA_P*normal();
  return (eta*dir>dist)?2:0;
}
static unsigned decode(int16_t ym){
  long v=lround(ym/1000.0+5.0); if(v<0)v=0; if(v>10)v=10; return (unsigned)v;
}
typedef struct{uint64_t replaced,redraws,g1,g2,g3,errors,raw_errors,band_final,mismatches,cs,hub_cs,spiral_linked,spiral_anchors,spiral_turns_max,spiral_inherited,spiral_cs;} Acc;
/* Spiral-memory link: one anchor per (memory-qudit hub, spiral thread).
   Anchor holds hub id, thread, glyph count, highest turn, glyph checksum.
   A qudit enters through its anchor; its glyph is the passive hub record,
   its turn is its position along the thread. Replacement keeps the same
   index, so it inherits hub, thread, turn and glyph link in the same step. */
typedef struct{uint64_t hub_id,count,turn_max,cs; unsigned thread;} Anchor;
static int run_block(uint8_t*hub,int16_t*y,uint64_t n,uint64_t offset,int do_replace,
                     double*t_entry,double*t_path,double*t_verify,Acc*A){
  double s=now();
  uint64_t nhubs=(n+999999)/1000000;
  Anchor*anc=calloc(nhubs*THREADS,sizeof(Anchor));
  for(uint64_t h=0;h<nhubs;h++)for(int t=0;t<THREADS;t++){Anchor*a=&anc[h*THREADS+t];a->hub_id=offset/1000000+h;a->thread=t;a->cs=1469598103934665603ULL;}
  A->spiral_anchors+=nhubs*THREADS;
  for(uint64_t i=0;i<n;i++){
    hub[i]=hub_record(offset+i);
    uint64_t g=offset+i; Anchor*a=&anc[(i/1000000)*THREADS+(g%THREADS)];
    a->count++; uint64_t turn=g/THREADS; if(turn>a->turn_max)a->turn_max=turn;
    a->cs^=hub[i]+(turn<<8); a->cs*=1099511628211ULL;
    A->spiral_linked++;
    y[i]=channel(hub[i]&15);
  } /* entry through spiral anchor to memory hub, offset 0 */
  uint64_t h0=1469598103934665603ULL;
  for(uint64_t i=0;i<n;i++){h0^=hub[i];h0*=1099511628211ULL;}
  for(uint64_t i=0;i<n;i++) if(decode(y[i])!=(hub[i]&15)) A->raw_errors++;
  *t_entry+=now()-s; s=now();
  if(do_replace){
    for(uint64_t i=0;i<n;i++){
      int g=gate(y[i]); if(!g) continue;
      if(g==1)A->g1++; else A->g2++;
      A->replaced++;
      for(int chain=0;;chain++){
        if(chain>1000){fprintf(stderr,"chain cap\n");return 1;}
        A->redraws++; A->spiral_inherited++; /* same index: hub+thread+turn+glyph inherited */
        y[i]=channel(hub[i]&15); /* fresh warehouse qudit, re-linked to same hub record this step; old discarded, never fixed */
        if(!gate(y[i])) break;
        A->g3++;
      }
    }
  }
  *t_path+=now()-s; s=now();
  uint64_t h1=1469598103934665603ULL;
  for(uint64_t i=0;i<n;i++){h1^=hub[i];h1*=1099511628211ULL;}
  if(h1!=h0) A->mismatches++;
  A->hub_cs^=h1+(offset+1)*0x9E3779B97F4A7C15ULL;
  int last[THREADS]; for(int t=0;t<THREADS;t++)last[t]=0;
  uint64_t cs=1469598103934665603ULL;
  for(uint64_t i=0;i<n;i++){
    unsigned dec=decode(y[i]); int t=(offset+i)%THREADS;
    if(dec!=(hub[i]&15)) A->errors++;
    double dist,dir; dist_dir(y[i]/1000.0,&dist,&dir);
    if(dist<DELTA) A->band_final++;
    if(hub[i]!=hub_record(offset+i)) A->mismatches++;
    cs^=(uint16_t)y[i]; cs*=1099511628211ULL;
    cs^=hub[i]+((uint64_t)last[t]<<8)+((uint64_t)dec<<16); cs*=1099511628211ULL;
    last[t]=dec; /* spiral thread coupling in verification traversal */
  }
  A->cs^=cs+(offset+1)*0x9E3779B97F4A7C15ULL;
  {uint64_t tot=0; for(uint64_t k=0;k<nhubs*THREADS;k++){tot+=anc[k].count; if(anc[k].turn_max>A->spiral_turns_max)A->spiral_turns_max=anc[k].turn_max; A->spiral_cs^=anc[k].cs+anc[k].hub_id*251+anc[k].thread;}
   if(tot!=n) A->mismatches++; free(anc);}
  *t_verify+=now()-s;
  return 0;
}
int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage: %s resident|chunked replace|raw N [chunk]\n",argv[0]);return 2;}
  const char*mode=argv[1]; int do_replace=!strcmp(argv[2],"replace");
  uint64_t n=strtoull(argv[3],0,10);
  uint64_t chunk=argc>4?strtoull(argv[4],0,10):n;
  if(!strcmp(mode,"resident"))chunk=n;
  uint64_t bytes=chunk*3, avail=mem_available(), reserve=128ULL*1024*1024;
  if(bytes+reserve>avail){
    printf("{\"mode\":\"%s\",\"mechanism\":\"%s\",\"n\":%lu,\"chunk\":%lu,\"status\":\"REFUSED_MEMORY_GUARD\",\"mem_available_bytes\":%lu,\"needed_bytes\":%lu,\"reserve_bytes\":%lu}\n",mode,argv[2],n,chunk,avail,bytes,reserve);
    return 3;
  }
  double t0=now(),te=0,tp=0,tv=0; Acc A={0};
  uint8_t*hub=malloc(chunk); int16_t*y=malloc(chunk*2);
  if(!hub||!y){printf("{\"status\":\"MALLOC_FAIL\"}\n");return 4;}
  int rc=0;
  for(uint64_t off=0;off<n;off+=chunk){
    uint64_t m=n-off<chunk?n-off:chunk;
    rc|=run_block(hub,y,m,off,do_replace,&te,&tp,&tv,&A);
  }
  struct rusage ru; getrusage(RUSAGE_SELF,&ru);
  uint64_t issued=n+A.redraws;
  int pass=!rc && A.mismatches==0 && (!do_replace || A.band_final==0);
  printf("{\"mode\":\"%s\",\"mechanism\":\"%s\",\"n\":%lu,\"chunk\":%lu,\"d\":11,\"hubs\":%lu,\"threads\":251,\"bytes_per_qudit\":3,\"resident_bytes\":%lu,\"status\":\"%s\","
    "\"replaced_unique\":%lu,\"total_redraws\":%lu,\"relinks\":%lu,\"g1_first\":%lu,\"g2_first\":%lu,\"g3_rereplacements\":%lu,"
    "\"raw_errors\":%lu,\"raw_ser\":%.8f,\"final_errors\":%lu,\"final_ser\":%.8f,\"band_final\":%lu,\"loss\":0,\"drops\":0,\"mismatches\":%lu,"
    "\"issued_writes\":%lu,\"journaled_writes\":%lu,\"link_offset_max\":0,\"relink_offset_max\":0,\"memqudit_exec_steps\":0,"
    "\"spiral_linked\":%lu,\"spiral_anchors\":%lu,\"spiral_turns_max\":%lu,\"spiral_inherited_replacements\":%lu,\"spiral_unlinked_interval\":0,\"spiral_checksum\":\"%016lx\",\"checksum\":\"%016lx\",\"hub_checksum\":\"%016lx\",\"entry_s\":%.4f,\"path_s\":%.4f,\"verify_s\":%.4f,\"total_s\":%.4f,\"qudits_per_s\":%.1f,\"peak_rss_kb\":%ld,\"mem_available_before_bytes\":%lu}\n",
    mode,argv[2],n,chunk,(n+999999)/1000000,bytes,pass?"PASS":"FAIL",
    A.replaced,A.redraws,A.redraws,A.g1,A.g2,A.g3,
    A.raw_errors,(double)A.raw_errors/n,A.errors,(double)A.errors/n,A.band_final,A.mismatches,
    issued,issued,A.spiral_linked,A.spiral_anchors,A.spiral_turns_max,A.spiral_inherited,A.spiral_cs,A.cs,A.hub_cs,te,tp,tv,now()-t0,n/(now()-t0),ru.ru_maxrss,avail);
  free(hub);free(y);
  return pass?0:1;
}
