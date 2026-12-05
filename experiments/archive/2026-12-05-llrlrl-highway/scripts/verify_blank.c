// Blank-start LLRLRL persistence certificate, y down, north = 0.
// cc -O3 -std=c11 -Wall -Wextra verify.c -o verify && ./verify
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

enum { W=8192, H=W/2, P=220, D=-2 };
static const uint64_t T=1076356750;
static const char rule[]="LLRLRL";
static const int dx[]={0,1,0,-1}, dy[]={-1,0,1,0};
static unsigned char *grid;

static int inside(int x,int y) { return x>=0 && x<W && y>=0 && y<W; }
static size_t idx(int x,int y) { return (size_t)y*W+x; }
static unsigned char sample(const unsigned char *g,int x,int y) {
    return inside(x,y) ? g[idx(x,y)] : 0;
}
static int step(int *x,int *y,int *heading) {
    if(!inside(*x,*y)) { fputs("Escaped before certification\n",stderr); exit(1); }
    size_t j=idx(*x,*y);
    int colour=grid[j];
    grid[j]=colour==5 ? 0 : colour+1;
    *heading=(*heading+(rule[colour]=='L' ? 3 : 1)) & 3;
    *x+=dx[*heading]; *y+=dy[*heading];
    return colour;
}
int main(void) {
    const size_t size=(size_t)W*W;
    grid=calloc(size,1);
    unsigned char *before=malloc(size),*seen=calloc(size,1);
    if(!grid||!before||!seen) return 2;
    int x=H,y=H,h=0;
    for(uint64_t t=0;t<T-1;t++) step(&x,&y,&h);
    int previous_read=step(&x,&y,&h);
    memcpy(before,grid,size);
    int startx=x,starty=y,starth=h,fx[P],fy[P];
    char word[P+1];
    size_t footprint=0;
    for(int i=0;i<P;i++){
        fx[i]=x; fy[i]=y;
        int first=1;
        for(int j=0;j<i;j++) if(fx[j]==x && fy[j]==y) first=0;
        footprint+=(size_t)first;
        word[i]=(char)('0'+step(&x,&y,&h));
    }
    word[P]='\0';
    if(previous_read==word[P-1]-'0') return 6;
    if(h!=starth||x-startx!=D||y-starty!=D) return 3;
    size_t checks=0,nonzero=0;
    for(int i=0;i<P;i++) {
        for(int a=fx[i],b=fy[i];inside(a,b);a+=D,b+=D) {
            size_t z=idx(a,b);
            if(seen[z]) continue;
            seen[z]=1; checks++;
            nonzero+=(before[z]!=0);
            if(before[z]!=sample(grid,a+D,b+D)) {
                fprintf(stderr,"Mismatch at (%d,%d)\n",a-H,b-H); return 4;
            }
        }
    }
    for(int p=1;p<P;p++) if(P%p==0) {
        int same=1; for(int i=p;i<P;i++) if(word[i]!=word[i%p]) {same=0;break;}
        if(same) return 5;
    }
    printf("%s by t=%llu: (%d,%d) heading %d -> (%d,%d) heading %d\n",
           rule,(unsigned long long)T,startx-H,starty-H,starth,x-H,y-H,h);
    printf("Least read-colour period=%d; footprint=%zu; comparisons=%zu; nonzero=%zu\n",
           P,footprint,checks,nonzero);
    printf("Last preceding lag-220 comparison fails: %d != %c\n",previous_read,word[P-1]);
    puts(word);
    free(grid);free(before);free(seen);
    return 0;
}
