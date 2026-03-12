export interface RegisterPayload {
  name: string;
  username:string;
  role:string;
  email: string;
  password: string;
}


export interface LoginPayload {
  username:string;
  password: string;
}