export interface Breakpoints {
  xs: number;
  sm: number;
  md: number;
  lg: number;
  xl: number;
}

export interface BreakpointGrid extends Breakpoints {}

export interface CarouselConfig {
  grid: BreakpointGrid;
  gridBreakpoints: Breakpoints;
}
