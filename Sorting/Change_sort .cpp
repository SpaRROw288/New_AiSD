#include <stdio.h>
#include <iostream>
#include <vector>
using namespace std;




void selectionsort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n - 1; i++) {
        int min_ind = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] > arr[min_ind]){
                            min_ind = j;
            }

        }
        if (i != min_ind) { 
            swap(arr[i], arr[min_ind]);
        }
    }
}


int main() {
    int x;
    vector<int> arr;
    while (cin >> x) {
        arr.push_back(x);

    }

    selectionsort(arr);
    for (int i = 0; i < arr.size(); i++) {
        cout << arr[i] << " ";

    }
    cout << endl;
    return 0;
}