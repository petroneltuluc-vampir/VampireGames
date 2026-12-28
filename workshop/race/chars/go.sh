cd $(dirname $0); g++ -O3 -march=native -ffast-math -std=c++17 chars2.cpp -o chars -lpthread 2>&1 | grep -E "error" | head; time timeout 170 ./chars $1 $2 "${3:-all}" .
