#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <sys/resource.h>
#define D 11
#define THREADS 251
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec/1e9;}
static uint64_t mem_available(void){FILE*f=fopen("/proc/meminfo","r");char l[256];uint64_t kb=0;while(fgets(l,sizeof l,f)){if(sscanf(l,"MemAvailable: %lu kB",&kb)==1)break;}fclose(f);return kb*1024;}
static uint16_t initial(uint64_t i){
  uint64_t x=i+0x9E3779B97F4A7C15ULL;
  x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL;
  x=(x^(x>>27))*0x94D049BB133111EBULL;
  x^=x>>31;
  unsigned level=x%D, phase=(x>>8)%D, thread=i%THREADS;
  return (uint16_t)(level|(phase<<4)|(thread<<8));
}
static int mod11(int x){x%=D;return x<0?x+D:x;}
/* run one resident block; returns 0 pass. Fills times/checksum */
static int run_block(uint16_t*a,uint64_t n,uint64_t offset,double*t_init,double*t_ops,double*t_verify,uint64_t*cs,uint64_t*mism){
  double s=now();
  for(uint64_t i=0;i<n;i++)a[i]=initial(offset+i);
  *t_init+=now()-s; s=now();
  for(uint64_t i=0;i<n;i++){ /* X then Z */
    unsigned l=a[i]&15,p=(a[i]>>4)&15,t=a[i]>>8;
    l=mod11(l+1+(t%5));
    p=mod11(p+3*(int)l+1);
    a[i]=(uint16_t)(l|(p<<4)|(t<<8));
  }
  for(uint64_t i=THREADS;i<n;i++){ /* spiral coupling, previous on same thread */
    unsigned l=a[i]&15;
    l=mod11(l+(a[i-THREADS]&15)+((a[i-THREADS]>>4)&15));
    a[i]=(uint16_t)((a[i]&0xFFF0)|l);
  }
  uint64_t h=1469598103934665603ULL;
  for(uint64_t i=0;i<n;i++){h^=a[i];h*=1099511628211ULL;}
  *cs^=h+(offset+1)*0x9E3779B97F4A7C15ULL;
  *t_ops+=now()-s; s=now();
  for(uint64_t i=n;i-- > THREADS;){ /* inverse coupling, reverse */
    unsigned l=a[i]&15;
    l=mod11((int)l-(a[i-THREADS]&15)-((a[i-THREADS]>>4)&15));
    a[i]=(uint16_t)((a[i]&0xFFF0)|l);
  }
  uint64_t m=0;
  for(uint64_t i=0;i<n;i++){ /* inverse Z, inverse X, full verify */
    unsigned l=a[i]&15,p=(a[i]>>4)&15,t=a[i]>>8;
    p=mod11((int)p-3*(int)l-1);
    l=mod11((int)l-1-(int)(t%5));
    uint16_t v=(uint16_t)(l|(p<<4)|(t<<8));
    a[i]=v;
    if(v!=initial(offset+i))m++;
  }
  *mism+=m; *t_verify+=now()-s;
  return m!=0;
}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: %s resident|chunked N [chunk]\n",argv[0]);return 2;}
  const char*mode=argv[1];
  uint64_t n=strtoull(argv[2],0,10);
  uint64_t chunk=argc>3?strtoull(argv[3],0,10):n;
  if(!strcmp(mode,"resident"))chunk=n;
  uint64_t bytes=chunk*2, avail=mem_available(), reserve=128ULL*1024*1024;
  if(bytes+reserve>avail){
    printf("{\"mode\":\"%s\",\"n\":%lu,\"chunk\":%lu,\"status\":\"REFUSED_MEMORY_GUARD\",\"mem_available_bytes\":%lu,\"needed_bytes\":%lu,\"reserve_bytes\":%lu}\n",mode,n,chunk,avail,bytes,reserve);
    return 3;
  }
  double t0=now(),ti=0,to=0,tv=0; uint64_t cs=0,mism=0;
  uint16_t*a=malloc(bytes);
  if(!a){printf("{\"mode\":\"%s\",\"n\":%lu,\"status\":\"MALLOC_FAIL\"}\n",mode,n);return 4;}
  int rc=0;
  for(uint64_t off=0;off<n;off+=chunk){
    uint64_t m=n-off<chunk?n-off:chunk;
    rc|=run_block(a,m,off,&ti,&to,&tv,&cs,&mism);
  }
  struct rusage ru; getrusage(RUSAGE_SELF,&ru);
  printf("{\"mode\":\"%s\",\"n\":%lu,\"chunk\":%lu,\"d\":11,\"bytes_per_qudit\":2,\"resident_bytes\":%lu,\"status\":\"%s\",\"mismatches\":%lu,\"checksum\":\"%016lx\",\"init_s\":%.4f,\"ops_checksum_s\":%.4f,\"inverse_verify_s\":%.4f,\"total_s\":%.4f,\"peak_rss_kb\":%ld,\"mem_available_before_bytes\":%lu,\"operations\":\"X shift + Z phase + spiral thread coupling, per qudit\"}\n",
    mode,n,chunk,bytes,rc?"FAIL":"PASS",mism,cs,ti,to,tv,now()-t0,ru.ru_maxrss,avail);
  free(a);
  return rc;
}
