#include<stdio.h>

int main(void)
{
    int h;
    do
    {
        printf("Height? ");
        scanf("%d",&h);
    }
    while(h<=0||h>8);

    for(int i=1;i<=h;i++)
    {
        for(int j=0;j<h-i;j++)
        {
            printf(" ");
        }
        for(int k=0;k<i;k++)
        {
            printf("#");
        }
        printf("  ");
        for(int l=0;l<i;l++)
        {
            printf("#");
        }
        printf("\n");
    }
}
