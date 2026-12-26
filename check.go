package main

import (
	"bytes"
	"fmt"
	"github.com/d2lang/d2/d2compiler"
	"os"
)

func main() {
	for _, name := range os.Args[1:] {
		input, err := os.ReadFile(name)
		if err != nil {
			panic(err)
		}
		for _, limit := range []int64{0, 1048576, 1100000, 1200000, 2097152} {
			_, _, err := d2compiler.Compile(name, bytes.NewReader(input), &d2compiler.CompileOptions{MaxVariableExpansion: limit})
			fmt.Printf("%s %d %v\n", name, limit, err)
		}
	}
}
