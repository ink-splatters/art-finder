package search

import (
	"github.com/ink-splatters/art-finder/pkg/search/model"
)

type Service struct {
}

func New() *Service {
	return &Service{}
}

func (svc *Service) Search(query model.Query) <-chan model.Result {

}
