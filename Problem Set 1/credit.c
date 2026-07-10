#include<stdio.h>
#include<cs50.h>
int main(void)
{
    long number;
    do
    {
        number = get_long("Number: ");
    }
    while(number<0);

    long temp = number;
    int sum = 0;
    int position = 0;

    while(temp>0)
    {
        int digit = temp%10;
        if(position%2==0)
        {
            sum += digit;
        }
        else
        {
            int product = digit*2;
            sum += (product/10) + (product%10);
        }
        temp /= 10;
        position++;

    }

    if(sum%10 != 0)
    {
        printf("INVALID\n");
        return 0;
    }

    int length = 0;
    temp = number;

    while(temp>0)
    {
        temp /= 10;
        length++;
    }

    temp = number;

    while(temp>=100)
    {
        temp /= 10;
    }

    int two = temp;
    int one = temp/10;

    if(length == 15 && (two == 34 || two == 37))
    {
        printf("AMEX\n");
    }
    else if(length==16 && (two==51||two==52||two==53||two==54||two==55))
    {
        printf("MASTERCARD\n");
    }
    else if((length==13||length==16) && one==4)
    {
        printf("VISA\n");
    }
    else
    {
        printf("INVALID\n");
    }
}
