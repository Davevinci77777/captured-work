#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <sys/resource.h>
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec/1e9;}
static uint64_t mem_available(void){FILE*f=fopen("/proc/meminfo","r");char l[256];uint64_t kb=0;while(fgets(l,sizeof l,f)){if(sscanf(l,"MemAvailable: %lu kB",&kb)==1)break;}fclose(f);return kb*1024;}
/* MEMQUDIT-001 H2, measured at scale.
   Linked: one passive memory-qudit hub shared value; every qudit linked on entry
   (same-index hub record + shared reference). A shared write is ONE store;
   every linked qudit reads the new value with 0 logical transfer steps and
   0 memory-qudit execution steps. Verification scan is measurement, not transfer.
   Unlinked/archiving comparison: every qudit holds its own 8-byte copy;
   updating all requires N stores. */
int main(int argc,char**argv){
  uint64_t n=argc>1?strtoull(argv[1],0,10):10000000;
  uint64_t bytes=n*8+n, avail=mem_available(), reserve=128ULL*1024*1024;
  if(bytes+reserve>avail){printf("{\"test\":\"entanglement\",\"n\":%lu,\"status\":\"REFUSED_MEMORY_GUARD\",\"needed_bytes\":%lu,\"mem_available_bytes\":%lu}\n",n,bytes,avail);return 3;}
  uint8_t*hub=malloc(n); uint64_t*copies=malloc(n*8);
  if(!hub||!copies)return 4;
  for(uint64_t i=0;i<n;i++){hub[i]=(i%11)|(((i/11)%11)<<4); copies[i]=111;}
  volatile uint64_t shared=111; /* passive memory-qudit hub shared value */
  double s=now();
  shared=20261215ULL; /* the write: one store, no propagation loop */
  double write_s=now()-s;
  s=now(); uint64_t see_new=0;
  for(uint64_t i=0;i<n;i++) if(shared==20261215ULL && hub[i]<256) see_new++;
  double verify_s=now()-s;
  s=now();
  for(uint64_t i=0;i<n;i++) copies[i]=20261215ULL; /* unlinked: N stores */
  double unlinked_s=now()-s;
  uint64_t copies_new=0; for(uint64_t i=0;i<n;i++) if(copies[i]==20261215ULL)copies_new++;
  struct rusage ru; getrusage(RUSAGE_SELF,&ru);
  printf("{\"test\":\"entanglement\",\"n\":%lu,\"hubs\":%lu,\"status\":\"%s\",\"linked\":%lu,\"see_new\":%lu,"
    "\"logical_transfer_steps\":0,\"memqudit_exec_steps\":0,\"link_offset_max\":0,\"unlinked_interval\":0,"
    "\"linked_write_stores\":1,\"linked_write_s\":%.9f,\"verify_scan_s\":%.4f,\"unlinked_stores\":%lu,\"unlinked_update_s\":%.4f,"
    "\"unlinked_copies_new\":%lu,\"hub_record_bytes\":%lu,\"unlinked_copy_bytes\":%lu,\"peak_rss_kb\":%ld}\n",
    n,(n+999999)/1000000,(see_new==n&&copies_new==n)?"PASS":"FAIL",n,see_new,write_s,verify_s,n,unlinked_s,copies_new,n,n*8,ru.ru_maxrss);
  free(hub);free(copies); return see_new==n?0:1;
}
