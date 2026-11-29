
#include <iostream>
#include <vector>
using namespace std;

void InsertionSort(vector<int>& arr) {
    int n = (int)arr.size();
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i;
        while ((j >= 1) && (arr[j - 1] > key)) {
            arr[j] = arr[j - 1];
            j--;
        }
        arr[j] = key;
    }
}



int main() {
    int x;
    vector<int> arr;
    while (cin >> x) {
        arr.push_back(x);

    }
    InsertionSort(arr);
    for (int i = 0; i < arr.size(); i++){
        cout << arr[i] << ' ';

    }
    cout << endl;
    return 0;
}