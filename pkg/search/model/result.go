package model


type Result struct {
	Id           uint64
	Kind         Kind
	Name         string
	CensoredName string
	Explicitness Explicitness
	ArtworkUrls ArtworkUrls
	Detail
}
