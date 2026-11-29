
#include <iostream>
#include <vector>
using namespace std;

int BubbleSort(vector<int>& arr) {
    int n = (int)arr.size();
    long counter_iter = 0;
    for (int iter = 0; iter < n -1; iter++) {
        bool swapped = false;
        for (int i = 0; i < n - iter - 1; i++) {
            if (arr[i] > arr[i + 1]) {
                swap(arr[i], arr[i+1]);
                swapped = true;
                counter_iter++;
            }
        }
        if (!swapped) {
            break;
        }
    }
    return counter_iter;
}


int main() {
    int x;
    vector<int> arr;
    int count_dig;
    cin >> count_dig;
    for (int i = 0; i < count_dig; i++){
        cin >> x;
        arr.push_back(x);
    }

    cout << BubbleSort(arr);
   
    cout << endl;

    return 0;
}