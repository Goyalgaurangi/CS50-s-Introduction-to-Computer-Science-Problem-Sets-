#include<stdio.h>
#include<cs50.h>
int main(void)
{
    int change,coins=0;
    do
    {
         change = get_int("Change Owed: ");
    }
    while(change<0);
    coins += change/25;
    change %= 25;
    coins += change/10;
    change %= 10;
    coins += change/5;
    change %= 5;
    coins += change;
    printf("%d\n",coins);
}

