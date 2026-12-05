package model

type Explicitness string

const (
	Explicit Explicitness = "explicit"
	Cleaned Explicitness = "cleaned"
	NotExplicit Explicitness = "notExplicit"
)

