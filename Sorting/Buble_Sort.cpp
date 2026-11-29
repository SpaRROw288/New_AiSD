#include <stdio.h>
#include <iostream>
#include <vector>
using namespace std;

void BubbleSort(vector<int>& arr) {
    int n = (int)arr.size();
    for (int iter = 0; iter < n -1; iter++) {
        bool swapped = false;
        for (int i = 0; i < n - iter - 1; i++) {
            if (arr[i] < arr[i + 1]) {
                swap(arr[i], arr[i+1]);
                swapped = true;
            }
        }
        if (!swapped) {
            break;
        }
    }
}


int main() {
    int x;
    vector<int> arr;
    while (cin >> x) {
        arr.push_back(x);
    }
    BubbleSort(arr);
    for (int i = 0; i < (int)arr.size(); i++) {
        cout << arr[i] << ' ';

    }
    cout << endl;

    return 0;
}