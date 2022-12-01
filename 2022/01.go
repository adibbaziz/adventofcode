package main

import (
	"fmt"
	"os"
	"sort"
	"strconv"
	"strings"
)

func load_data(path string) ([]string, error) {
	content, err := os.ReadFile(path)
	if err != nil {
		return []string{}, err
	}

	return strings.Split(string(content), "\n"), nil
}

func parse_content(content []string) []int {
	parsed_content := []int{}
	for _, s := range content {
		if s != "" {
			parsed_int, _ := strconv.Atoi(s)
			parsed_content = append(parsed_content, parsed_int)
		} else {
			parsed_content = append(parsed_content, -1)
		}
	}

	return parsed_content
}

func compute_calories_per_elf(calories []int) []int {
	calories_per_elf := []int{}

	current_calories := 0
	for _, cal := range calories {
		if cal == -1 {
			calories_per_elf = append(calories_per_elf, current_calories)
			current_calories = 0
		} else {
			current_calories += cal
		}
	}
	calories_per_elf = append(calories_per_elf, current_calories)
	sort.Ints(calories_per_elf)
	return calories_per_elf
}

func compute_max_elf_calories(content []string) int {
	parsed_content := parse_content(content)
	calories_per_elf := compute_calories_per_elf(parsed_content)

	return calories_per_elf[len(calories_per_elf)-1]
}

func compute_3_max_calories(content []string) int {
	parsed_content := parse_content(content)
	calories_per_elf := compute_calories_per_elf(parsed_content)

	return calories_per_elf[len(calories_per_elf)-1] + calories_per_elf[len(calories_per_elf)-2] + calories_per_elf[len(calories_per_elf)-3]
}

func main() {
	content, err := load_data("./2022/data/01.txt")
	if err != nil {
		panic(err)
	}
	fmt.Println(compute_max_elf_calories(content))
	fmt.Println(compute_3_max_calories(content))
}
