package model

type Kind string

const (
	Book               Kind = "book"
	Album              Kind = "album"
	CoachedAudio       Kind = "coached-audio"
	FeatureMovie       Kind = "feature-movie"
	InteractiveBooklet Kind = "interactive-booklet"
	MusicVideo         Kind = "music-video"
	PDFPodcast         Kind = "pdf-podcast"
	PodcastEpisode     Kind = "podcast-episode"
	SoftwarePackage    Kind = "software-package"
	Song               Kind = "song"
	TVEpisode          Kind = "tv-episode"
	Artist 			   Kind = "artistFor"
)